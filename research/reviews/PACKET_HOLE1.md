# Packet for the review of HOLE1 (27 December 2026)
**Read:** [registration with result](../preregistrations/HOLE1.md). It was committed (e30af793) before any branch was asked; the result section was added at 97f170ce. What came before: [draft](../ideas/2026-12-27_HOLE1_draft.md).
**Claims to attack.** (1) With a far note that shares only the idea of the true rule among six far notes, Claude Haiku names a rule that solves the case in .54 of 41 cases, against .27 when asked again without notes and .34 with six far notes by lot (gain +.27 [+.04, +.50] and +.20 [+.01, +.38], kinds as clusters). (2) Where no such note is in view there is no gain. (3) The loop as a whole is not settled. (4) No harm shown.

|step|file (all under `results/HOLE1/` unless said)|replay (on a copy of the repository folder in scratch, never in place)|expected|
|---|---|---|---|
|true numbers of the 38 versions|check_numbers.txt|`python3 -B experiments/hole/check_numbers.py`|76 numbers within 1.4%|
|cases where the first list fails|first1.txt, cases.json|`python3 -B experiments/hole/branch.py cases`|77|
|prompts and who sees which note|calls.json|`python3 -B experiments/hole/branch.py calls`|same file; own note in view 41, 15, 21, 36, 0|
|answers|raw.json, raw_void.json|against the transcripts under `~/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/`: wf_c807c467-58e, wf_b30cc360-8d1, wf_ce65623e-d19, wf_df80c8de-7a6, wf_1954989c-2d6, wf_6cc32573-be3|156 usable|
|rules to programs|code2.json, code2_key.json|transcripts wf_709426c1-b20, wf_7819f9cc-2ef, wf_750a7c2e-bf3|2,638 rules|
|values of the programs|code2_light.jsonl.gz|own sample with own runner|same settling|
|verdict|read.txt, look1.txt|`python3 -B experiments/hole/branch.py read`; `cd experiments/hole; python3 -B look1.py rules`|as printed|

**Not proved, taken over:** the notes were written from the very rules; stories and versions were chosen by us; one solver, one answer per case and arm; the finder was fixed earlier (SHELF1) and only its order is used here.

**Where I would look for a hole**
1. Were the 41 cases really fixed before the answers (order of commits, own-note rule), and is the split fair to *again* and *lot*?
2. Is a "far" note really far, or does it give the rule away in nearly the same words? Read the own notes of the kinds that gain (news, walk, order, fund, land, offers).
3. Do the rules that count as *solved* really say the true rule, or do some hit the number by luck? The same for *wrong* and for *nothing fits*: does the coder refuse or miscode right rules, and more often in some arms? (One exact control failed: *walk, to the last turn*.)
4. Kinds as clusters, t with kinds less one, lower ends of .04 and .01: how do other sensible reckonings come out (rules as clusters, exact permutations, a mixed model)? Is +.27 against +.00 a real difference between the two sets?
5. The notes arms are told "in one of them something may be done that is also done at the unknown place"; *again* is not. *Lot* has the same sentence. Is that enough?
6. Changes after registering (reader of answers, stopping of programs): could any of them favour an arm?
7. Is "no gain where none is in view" anything more than a wide range around 0?
